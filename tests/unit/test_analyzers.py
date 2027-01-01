import unittest
from dataclasses import replace

from eco.analyzer import METRIC_DEFINITIONS, analyze_document, all_definitions, get_definition
from eco.config import config_from_dict, default_config
from eco.models.document import Document, Paragraph, Section


def make_document(texts, language="en", doc_id="doc-test"):
    paragraphs = tuple(Paragraph(f"p{i:04d}", i, text) for i, text in enumerate(texts, start=1))
    section = Section("s001", "Section", 1, paragraphs)
    return Document(
        id=doc_id,
        title="Test",
        author="Author",
        language=language,
        source="test",
        edition=None,
        license="own work",
        provenance="unit test",
        sections=(section,),
    )


def metrics_by_id(analysis):
    return {m.metric_id: m for m in analysis.metrics}


class AnalyzerTests(unittest.TestCase):
    def test_every_metric_maps_to_registered_construct(self):
        ids = [definition.id for definition in all_definitions()]
        self.assertEqual(len(ids), len(set(ids)))
        for definition in all_definitions():
            self.assertTrue(definition.construct)
            self.assertTrue(definition.description)
            self.assertTrue(definition.limitations)
            self.assertEqual(get_definition(definition.id), definition)
        self.assertEqual(set(ids), set(METRIC_DEFINITIONS))

    def test_document_and_section_analysis_are_reproducible(self):
        config = default_config("en")
        doc = make_document(["Short sentence. A longer second sentence follows here.", "Another paragraph!"])
        first, warnings = analyze_document(doc, config)
        second, warnings_again = analyze_document(doc, config)
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(warnings, warnings_again)
        values = metrics_by_id(first)
        self.assertEqual(values["sentence.count"].value, 3)
        self.assertEqual(values["sentence.count"].construct, "text_length_and_rhythm")
        self.assertIn("sentence.length.histogram", values)
        self.assertIsInstance(values["sentence.length.histogram"].value, dict)
        self.assertIn("p25", values["sentence.length.percentiles"].value)
        self.assertGreater(values["sentence.length.mean"].value, 0)
        self.assertEqual(values["paragraph.count"].value, 2)
        self.assertEqual(values["paragraph.dialogue_tagged_ratio"].value, 0.0)
        self.assertEqual(len(first.sections), 1)
        self.assertTrue(first.sections[0].metrics)

    def test_empty_text_handles_gracefully(self):
        config = default_config("en")
        analysis, warnings = analyze_document(make_document([]), config)
        values = metrics_by_id(analysis)
        self.assertEqual(values["sentence.count"].value, 0)
        self.assertIsNone(values["sentence.length.mean"].value)
        self.assertIsNone(values["lexical.type_token_ratio"].value)
        self.assertEqual(values["paragraph.count"].value, 0)
        self.assertIsNone(values["repetition.local_content_token_ratio"].value)
        self.assertTrue(any("no sentences" in w for m in analysis.metrics for w in m.warnings))

    def test_short_text_warnings(self):
        config = default_config("en")
        analysis, _ = analyze_document(make_document(["Tiny text."]), config)
        values = metrics_by_id(analysis)
        self.assertTrue(values["sentence.length.stdev"].warnings)
        self.assertTrue(values["lexical.mtld"].warnings)
        self.assertTrue(any("short sample" in w for w in values["readability.flesch_reading_ease"].warnings))

    def test_dialogue_heavy_text(self):
        config = default_config("en")
        doc = make_document(['"Hello," she said.', '"Where are you?"', '"Here."', "Narration only."])
        analysis, _ = analyze_document(doc, config)
        values = metrics_by_id(analysis)
        self.assertEqual(values["paragraph.dialogue_tagged_ratio"].value, 0.75)
        self.assertGreater(values["dialogue.character_ratio"].value, 0.5)

    def test_repetitive_prose_flagged_with_evidence(self):
        config = default_config("en")
        doc = make_document([
            "The dark road waited. The dark road was long. The dark road called again. The dark road was long."
        ])
        analysis, _ = analyze_document(doc, config)
        values = metrics_by_id(analysis)
        self.assertGreater(values["repetition.repeated_content_word_types"].value, 0)
        self.assertGreater(values["repetition.repeated_ngram_types"].value, 0)
        top_words = values["repetition.top_content_words"].value
        self.assertEqual(top_words[0], {"word": "dark", "count": 4})
        self.assertTrue(values["repetition.top_ngrams"].evidence)
        self.assertEqual(values["repetition.top_ngrams"].evidence[0].scope, "paragraph")
        self.assertGreater(values["repetition.local_content_token_ratio"].value, 0.0)

    def test_unsupported_language_skips_readability_and_syntax_with_warning(self):
        config = default_config("fr")
        doc = make_document(["Ceci est un texte simple."], language="fr")
        analysis, warnings = analyze_document(doc, config)
        ids = {m.metric_id for m in analysis.metrics}
        self.assertFalse(any(metric_id.startswith("readability.") for metric_id in ids))
        self.assertFalse(any(metric_id.startswith("syntax.") for metric_id in ids))
        self.assertTrue(any("readability metrics skipped" in w for w in warnings))
        self.assertTrue(any("syntax metrics skipped" in w for w in warnings))

    def test_excluded_metrics_and_analyzer_selection(self):
        config = config_from_dict({
            "project": {"language": "en"},
            "analysis": {"enabled_analyzers": ["sentence", "lexical"], "excluded_metrics": ["sentence.length.*"]},
        })
        analysis, _ = analyze_document(make_document(["One sentence here."]), config)
        ids = {m.metric_id for m in analysis.metrics}
        self.assertIn("sentence.count", ids)
        self.assertFalse(any(metric_id.startswith("sentence.length.") for metric_id in ids))
        self.assertIn("lexical.mtld", ids)
        self.assertFalse(any(metric_id.startswith("repetition.") for metric_id in ids))

    def test_paragraph_scope_and_predefined_config(self):
        config = config_from_dict({
            "project": {"language": "en"},
            "report": {"include_paragraph_results": True},
        })
        doc = make_document(["First paragraph. Two sentences.", "Second paragraph."])
        analysis, _ = analyze_document(doc, config)
        paragraphs = analysis.sections[0].paragraphs
        self.assertEqual([p.id for p in paragraphs], ["p0001", "p0002"])
        self.assertTrue(paragraphs[0].metrics)
        self.assertTrue(all(m.scope == "paragraph" for m in paragraphs[0].metrics))

    def test_readability_english_metrics(self):
        config = default_config("en")
        sentence = "The quick brown fox jumps over the lazy dog while the patient farmer watches the bright morning sky."
        doc = make_document([" ".join([sentence] * 10)])
        analysis, _ = analyze_document(doc, config)
        values = metrics_by_id(analysis)
        for formula in (
            "flesch_reading_ease",
            "flesch_kincaid_grade",
            "coleman_liau_index",
            "automated_readability_index",
            "smog_index",
        ):
            self.assertIn(f"readability.{formula}", values)
            self.assertIsNotNone(values[f"readability.{formula}"].value)
        self.assertTrue(any("SMOG is unreliable" in w for w in values["readability.smog_index"].warnings))



    def test_lamp_flags_editorial_candidates_with_evidence(self):
        config = default_config("en")
        doc = make_document([
            "At the end of the day, the reason is because this is a very really beautiful dark old strange thing.",
            "The machine stopped working after the storm.",
            "The machine stopped working after the storm.",
            "Yesterday the engineer was tired, and today she is ready.",
            "Despite of the warning, they continued.",
        ])
        analysis, warnings = analyze_document(doc, config)
        values = metrics_by_id(analysis)
        self.assertGreater(values["lamp.cliche_candidates"].value["count"], 0)
        self.assertGreater(values["lamp.awkward_phrasing_candidates"].value["count"], 0)
        self.assertGreater(values["lamp.vagueness_candidates"].value["count"], 0)
        self.assertGreater(values["lamp.purple_prose_candidates"].value["count"], 0)
        self.assertGreater(values["lamp.redundancy_candidates"].value["count"], 0)
        self.assertTrue(values["lamp.cliche_candidates"].evidence)
        self.assertTrue(values["lamp.cliche_candidates"].warnings)

    def test_lamp_skips_unsupported_languages(self):
        config = default_config("fr")
        analysis, warnings = analyze_document(make_document(["Ceci est un texte."], language="fr"), config)
        ids = {item.metric_id for item in analysis.metrics}
        self.assertFalse(any(item.startswith("lamp.") for item in ids))
        self.assertTrue(any("LAMP screening" in warning for warning in warnings))


if __name__ == "__main__":
    unittest.main()

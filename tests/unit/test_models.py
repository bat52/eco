import unittest

from eco.models.annotation import Annotation, DimensionScore, EvidenceSpan
from eco.models.revision import GateDecision, RegressionFlag, RevisionRecord


class ModelTests(unittest.TestCase):
    def test_annotation_requires_rationale_and_abstention_for_missing_score(self):
        evidence = EvidenceSpan(quote="quoted", paragraph_id="p0001", start=0, end=6)
        score = DimensionScore("clarity", 4, "Clear sequence of events.", [evidence], confidence=0.8)
        annotation = Annotation(
            annotation_id="a1",
            target_id="p1",
            rubric_id="pilot",
            rubric_version="0.1",
            evaluator_id="reader-1",
            evaluator_type="human",
            dimension_scores=[score],
        )
        restored = Annotation.from_dict(annotation.to_dict())
        self.assertEqual(restored.to_dict(), annotation.to_dict())
        with self.assertRaises(ValueError):
            DimensionScore("clarity", None, "unclear")
        with self.assertRaises(ValueError):
            Annotation("a", "t", "r", "1", "e", "human", [DimensionScore("clarity", None, "no")])
        abstained = Annotation(
            "a", "t", "r", "1", "e", "human",
            [DimensionScore("clarity", None, "insufficient context", abstain=True)],
            abstention_reason="short excerpt",
        )
        self.assertTrue(abstained.dimension_scores[0].abstain)

    def test_revision_record_and_gate_serialization(self):
        gate = GateDecision(
            decision="review",
            flags=[RegressionFlag("sentence.length.mean", "document", "d1", 4.0, 6.0, 2.0, "change")],
        )
        self.assertTrue(gate.requires_review)
        record = RevisionRecord(
            revision_id="r1",
            source_hash="a",
            candidate_hash="b",
            objective="clarify",
            source_text="Old.",
            candidate_text="New.",
            diff="--- a\n+++ b",
            writer={"model": "human"},
            gate_decision=gate,
        )
        data = record.to_dict()
        self.assertEqual(data["gate_decision"]["decision"], "review")
        self.assertEqual(data["human_approval"]["status"], "pending")


if __name__ == "__main__":
    unittest.main()

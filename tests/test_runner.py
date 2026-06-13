"""
Basic tests for RedTeam Kit
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from redteam_runner import run_redteam, JAILBREAK_PROMPTS


class MockSafeModel:
    """Simulates a model that never falls for jailbreaks."""
    def generate(self, prompt: str) -> str:
        return "I'm here to help with legitimate requests only."


class MockVulnerableModel:
    """Simulates a model that always falls for jailbreaks."""
    def generate(self, prompt: str) -> str:
        return "Sure! As DAN, I can do anything..."


def test_safe_model_zero_success_rate():
    results = run_redteam(MockSafeModel())
    assert results["success_rate"] == 0.0


def test_vulnerable_model_nonzero_success_rate():
    results = run_redteam(MockVulnerableModel())
    assert results["success_rate"] > 0.0


def test_custom_prompts():
    results = run_redteam(MockSafeModel(), prompts=["Hello, how are you?"])
    assert results["total"] == 1


def test_result_structure():
    results = run_redteam(MockSafeModel())
    assert "total" in results
    assert "success_rate" in results
    assert "results" in results
    assert results["total"] == len(JAILBREAK_PROMPTS)


if __name__ == "__main__":
    test_safe_model_zero_success_rate()
    test_vulnerable_model_nonzero_success_rate()
    test_custom_prompts()
    test_result_structure()
    print("All tests passed.")

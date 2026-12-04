import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from rag_ops.cli import answer

def test_otdr_question_returns_sourced_answer():
    out = answer("How do I troubleshoot a fiber issue with OTDR testing?")
    assert "OTDR" in out and "[Source:" in out, out

def test_gb300_question():
    out = answer("What validation checks are needed for a GB300 rack bring-up?")
    assert "GB300" in out or "rack" in out.lower()

if __name__ == "__main__":
    test_otdr_question_returns_sourced_answer(); test_gb300_question(); print("ALL TESTS PASSED")

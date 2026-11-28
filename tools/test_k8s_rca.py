"""Offline tests (no model, no cluster). Run: python3 -m pytest tools/ or python3 tools/test_k8s_rca.py"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k8s_rca

RAW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "eval", "raw")


def sample_files(n=2):
    return sorted(glob.glob(os.path.join(RAW, "*", "*.txt")))[::7][:n]


def test_echo_backend_pretty_and_json(capsys):
    files = sample_files()
    assert len(files) == 2
    for f in files:
        assert k8s_rca.main(["--backend", "echo", "--bundle-file", f]) == 0
        assert "Category:   bad_command" in capsys.readouterr().out
        assert k8s_rca.main(["--backend", "echo", "--json", "--bundle-file", f]) == 0
        assert json.loads(capsys.readouterr().out)["category"] == "bad_command"


def test_extract_json_robust():
    assert k8s_rca.extract_json('```json\n{"category":"a","fix":"b"}\n```')["category"] == "a"
    assert k8s_rca.extract_json('<think>{x}</think> pre {"category":"oom_killed"} post')["category"] == "oom_killed"
    assert k8s_rca.extract_json("no json here") is None


def test_invalid_json_exit_2(monkeypatch, capsys):
    monkeypatch.setattr(k8s_rca, "make_gen", lambda a: (lambda p: "I think it is OOM"))
    assert k8s_rca.main(["--bundle-file", sample_files(1)[0]]) == 2
    assert "I think it is OOM" in capsys.readouterr().out


if __name__ == "__main__":
    import pytest
    sys.exit(pytest.main([__file__, "-q"]))

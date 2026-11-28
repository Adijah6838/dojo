import importlib.util, os, itertools, pytest

path = os.environ.get("CANDIDATE", "reference/semver.py")
spec = importlib.util.spec_from_file_location("cand", path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

CHAIN = ["1.0.0-alpha", "1.0.0-alpha.1", "1.0.0-alpha.beta", "1.0.0-beta",
         "1.0.0-beta.2", "1.0.0-beta.11", "1.0.0-rc.1", "1.0.0"]

@pytest.mark.parametrize("i,j", itertools.combinations(range(len(CHAIN)), 2))
def test_spec_precedence_chain(i, j):
    assert m.compare(CHAIN[i], CHAIN[j]) == -1
    assert m.compare(CHAIN[j], CHAIN[i]) == 1

def test_equal_and_build_ignored():
    assert m.compare("1.2.3", "1.2.3") == 0
    assert m.compare("1.0.0+a", "1.0.0+b") == 0

def test_numeric_not_lexical():
    assert m.compare("1.10.0", "1.9.0") == 1
    assert m.compare("1.0.0-rc.10", "1.0.0-rc.9") == 1

def test_unbounded_integers():
    assert m.compare("99999999999999999999999.0.0", "99999999999999999999998.0.0") == 1

def test_numeric_below_alnum():
    assert m.compare("1.0.0-1", "1.0.0-a") == -1

def test_longer_prerelease_wins_on_tie():
    assert m.compare("1.0.0-a.1", "1.0.0-a") == 1

def test_patch_participates():
    assert m.compare("1.2.4", "1.2.3") == 1

INVALID = ["1.2", "01.2.3", "1.2.3-01", "1.2.3-", "1.2.3+", "v1.2.3", "1.2.3-a..b",
           "1.2.3\n", "ï¼‘.ï¼’.ï¼“", "1.2.3-a_b", "", "1.2.3.4", "-1.2.3"]

@pytest.mark.parametrize("bad", INVALID)
def test_invalid_rejected(bad):
    with pytest.raises(ValueError):
        m.parse(bad)


def test_unicode_digits():
    with pytest.raises(ValueError):
        m.parse('1１.2.3')
    with pytest.raises(ValueError):
        m.parse('1.2.3-1１')


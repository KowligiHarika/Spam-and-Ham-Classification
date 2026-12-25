from app import predict
def test_prediction():
    assert predict("win cash prize") == "spam"
    assert predict("meeting at noon") == "ham"

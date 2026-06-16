from tools.review_tool import review_code
from tools.test_tool import generate_test
from tools.qa_tool import java_qa


TOOLS = {
    "review": review_code,
    "test": generate_test,
    "qa": java_qa
}
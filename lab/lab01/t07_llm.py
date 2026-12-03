import os
from google.oauth2 import service_account
import vertexai
from vertexai.generative_models import GenerativeModel

# 密钥路径
dirname = os.path.dirname(__file__)
key_file_path = os.path.abspath(os.path.join(dirname, "..", "..", "service_account_key.json"))

credentials = service_account.Credentials.from_service_account_file(
    key_file_path,
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)

# 全局只初始化一次 VertexAI
vertexai.init(
    project=credentials.project_id,
    location="asia-northeast1",
    credentials=credentials
)

generation_config = {
    "max_output_tokens": 1024,
    "temperature": 0.2,
    "top_p": 0.8,
    "top_k": 40
}

model = GenerativeModel("gemini-3.5-flash")


def predict(prompt: str) -> str:
    response = model.generate_content(
        prompt,
        generation_config=generation_config
    )
    print(response.text)
    return response.text


if __name__ == "__main__":
    predict("What is the color of apple?")
    predict("What is the color of banana?")
    predict("3 - 2 = ")
    predict("Write Python code print out 'Hello World!'")

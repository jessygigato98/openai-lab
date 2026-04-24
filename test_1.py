from openai import OpenAI
import dotenv

api_key = dotenv.get_key(".env", "OPENAI_API_KEY")

client = OpenAI(
  api_key=api_key
)

response = client.responses.create(
  model="gpt-5-nano",
  input="explain the theory of relativity in simple terms",
  store=True,
)

print(response.output_text);

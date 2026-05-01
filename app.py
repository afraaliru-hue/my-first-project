from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential

# ضع بياناتك هنا
endpoint = "https://models.inference.azure.com"
token = "YOUR_GITHUB_TOKEN"
model_name = "meta-llama-3-8b-instruct"

# إنشاء العميل
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

# إرسال الطلب
response = client.complete(
    messages=[
        SystemMessage(content="Analyze the sentiment of the following review. Respond with only one word: positive, neutral, or negative."),
        UserMessage(content="The product was amazingly horrible")
    ],
    model=model_name,
    temperature=1,
    max_tokens=1000,
    top_p=1
)

# طباعة النتيجة
print(response.choices[0].message.content)

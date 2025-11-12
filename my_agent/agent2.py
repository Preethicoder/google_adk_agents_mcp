from google import genai
from google.genai.types import Tool, GenerateContentConfig

client = genai.Client(api_key="AIzaSyACJV891Z8OIPeFTCQDFvSAvGo3C5yvs3k")
model_id = "gemini-2.5-flash-lite"

tools = [
  {"url_context": {}},
]

url1 = "https://www.recipetineats.com/my-very-best-vanilla-cake/"
url2 = "https://sallysbakingaddiction.com/vanilla-cake/"

response = client.models.generate_content(
    model=model_id,
    contents=f"Compare the ingredients and cooking times from the recipes at {url1} and {url2}",
    config=GenerateContentConfig(
        tools=tools,
    )
)


# For verification, you can inspect the metadata to see which URLs the model retrieved
# --- SAFE CODE ---
if response.candidates:
    # Check if the content is not None
    if response.candidates[0].content is not None:
        # Check if parts exist and are iterable
        if hasattr(response.candidates[0].content, 'parts'):
            for each in response.candidates[0].content.parts:
                print(each.text)
        else:
            print("Response content is present but has no 'parts' to iterate over.")
    else:
        # This is where the error likely originates (content being None)
        print("Response content is NONE. The request may have been blocked by safety filters.")
        # Optional: Print safety ratings for more detail
        if response.candidates[0].safety_ratings:
            print("Safety Ratings:")
            for rating in response.candidates[0].safety_ratings:
                print(f"- {rating.category.name}: {rating.probability.name}")
else:
    print("The response has no candidates. The request may have failed entirely.")
from google import genai
import os

os.environ["GEMINI_API_KEY"] = "AIzaSyBk54AXi8RP4d_kya6bWbsjexCguNmwf_Q"

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

try:
    print("Listing models...")
    # The new SDK might use a different method to list models, checking documentation or trying standard expected path
    # Actually for google-genai, it is client.models.list() usually.
    # But let's try a simple generation with 'gemini-1.5-flash-8b' or similar if we can't list.
    # Let's try to just print what we can find.
    
    # According to new SDK: 
    # for model in client.models.list():
    #     print(model.name)
    pass
except Exception as e:
    print(f"Error listing models: {e}")

# Let's try to force a known good model for free tier if possible.
# Common free tier models: gemini-1.5-flash, gemini-1.5-pro, gemini-pro (1.0)

print("Trying gemini-1.5-flash-001...")
try:
    client.models.generate_content(model='gemini-1.5-flash-001', contents="Hi")
    print("SUCCESS: gemini-1.5-flash-001")
except Exception as e:
    print(f"FAIL: gemini-1.5-flash-001 - {e}")

print("Trying gemini-1.5-flash...")
try:
    client.models.generate_content(model='gemini-1.5-flash', contents="Hi")
    print("SUCCESS: gemini-1.5-flash")
except Exception as e:
    print(f"FAIL: gemini-1.5-flash - {e}")

print("Trying gemini-pro...")
try:
    client.models.generate_content(model='gemini-pro', contents="Hi")
    print("SUCCESS: gemini-pro")
except Exception as e:
    print(f"FAIL: gemini-pro - {e}")

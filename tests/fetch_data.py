from bracelet import *

api_test = bracelet.Bracelet(debug=True, endpoint="https://bracelet.oriaxen.com")

print(bracelet.__version__)
print(bracelet.__endpoint__)
print(api_test)

print(api_test.fetch_data("448b2ed4-d03e-4dee-857c-14e03d3f688c"))

# Should return:
"""
{
  "kv": {
      "Location": "Dover, DE"
  },
  "status": "unknown",
  "user": {
    "avatar_url": "https://files.yapper.website/avatars/448b2ed4-d03e-4dee-857c-14e03d3f688c/r2-1793004658462-e2crn9-t.webp",
    "badges": [
      "bug_hunter",
      "bot_dev",
      "streak_30"
    ],
    "banner_url": "https://files.yapper.website/banners/448b2ed4-d03e-4dee-857c-14e03d3f688c/r2-1793002730758-40xxfw.webp",
    "bio": "Just a small developer/youtuber",
    "created_at": "2026-10-18T23:16:54.187369+00:00",
    "display_name": "LeAndre",
    "id": "448b2ed4-d03e-4dee-857c-14e03d3f688c",
    "object": "user",
    "pronouns": "he/him",
    "username": "leandre"
  }
}
"""

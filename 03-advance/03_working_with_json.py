# ==========================================
# working with JSON
# ==========================================

"""
INTRODUCTION TO JSON
--------------------
- Json stands for JavaScript object notation.
- It is specially used to transfer data from one application to another application.
- It used to store data in a structured format.


Where is JSON used in real-world development?

Technology	            JSON usage
--------------------------------------------------------------------------
REST APIs	        |       Sending and receiving data
AI/LLM APIs	        |       Sending prompts and receiving responses
MongoDB	            |       BSON-based document storage (JSON-like structure)
Web applications    |       Frontend-backend communication
Configuration	    |       Application settings
Streamlit projects	|       Integrating external API data
---------------------------------------------------------------------------

Example :
{
    "id":1,
    "name":"Alex,
    "age":23
}
"""

# example
import json

data = '{"key1":"value1", "key2":"value2"}'
print(data)
print(type(data))

newData = json.loads(data)
print(newData)
print(type(newData))
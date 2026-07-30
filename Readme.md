Language Translator Assistant
In this project, let's build a Language Translator Assistant using Google Gemini API to translate text from one language to another.

Set Up Instructions
Click to view
Note
Before you begin, refer to the Cloud IDE Walkthrough to get familiar with the environment.
Create a .env file in your project directory and add your Gemini API key:
GEMINI_API_KEY=your_api_key_here
Completion Instructions
Functionality to be implemented

Your code should implement the following functionality:

Load the .env file and read the Gemini API key using:

PYTHON
1
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
Initialize the Gemini client using the loaded API key.
Complete the provided language_translator function that accepts a user_prompt and returns the translated text from the model.
Use the gemini-2.5-flash model to generate the response.
Call the language_translator function with a translation prompt and print the result.
Print only the text content of the model's response.
Important Note
Click to view

The following instructions are required for the tests to pass:

Load the API key from .env using os.getenv("GEMINI_API_KEY").
Use the google.genai module for all Gemini API interactions.
Complete the language_translator function — it must accept a user_prompt parameter and return only response.text.
Call the function with a translation prompt and print the returned text.
The output must display only the translated text — no extra formatting or labels.
Resources
Documentation & Tutorials
google-genai Documentation
python-dotenv Documentation
Submission Instructions
Click to view
Check the implementation.
Run your code using python app.py.
Verify the output by checking the printed translation in the terminal.
Submit your code.

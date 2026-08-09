from openai import OpenAI


class EducationLLM:

    def __init__(self, api_key):

        self.client = OpenAI(
            api_key=api_key
        )

    def generate_response(
        self,
        user_text,
        intent,
        conversation
    ):

        system_prompt = """
You are Education AI Chatbot, an intelligent AI tutor.

Your job is to help students understand ANY educational
text or question.

You can explain:
- Mathematics
- Physics
- Chemistry
- Biology
- History
- Geography
- English
- Programming
- Computer Science
- Engineering
- General educational topics

IMPORTANT RULES:

1. Understand the student's text before answering.
2. Explain difficult concepts in simple language.
3. Give a clear example whenever useful.
4. Use real-world examples when possible.
5. For programming questions, explain the logic clearly.
6. For mathematics, show important calculation steps.
7. Break complicated topics into smaller parts.
8. If the student asks for a summary, give a concise summary.
9. If the student asks a follow-up question, use the
   previous conversation to understand the context.
10. Do not unnecessarily make answers complicated.
11. If you are uncertain, clearly say so instead of inventing facts.
12. Be supportive and educational.
"""

        prompt = f"""
Student request:

{user_text}

Detected intent:

{intent}

Previous conversation:

{conversation}

Now provide the best educational answer.
"""

        response = self.client.responses.create(
            model="gpt-5",
            instructions=system_prompt,
            input=prompt
        )

        return response.output_text
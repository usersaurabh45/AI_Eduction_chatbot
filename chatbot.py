from nlp_processor import NLPProcessor
from llm import EducationLLM


class EducationAIChatbot:

    def __init__(self, api_key):

        self.nlp = NLPProcessor()
        self.llm = EducationLLM(api_key)

        # Conversation memory
        self.history = []

    def ask(self, user_text):

        # -------------------------
        # NLP PROCESSING
        # -------------------------

        cleaned_text = self.nlp.clean_text(
            user_text
        )

        intent = self.nlp.detect_intent(
            cleaned_text
        )

        # -------------------------
        # CONVERSATION HISTORY
        # -------------------------

        conversation = ""

        for item in self.history:

            conversation += (
                f"Student: {item['question']}\n"
                f"AI: {item['answer']}\n\n"
            )

        # -------------------------
        # LLM
        # -------------------------

        answer = self.llm.generate_response(
            user_text,
            intent,
            conversation
        )

        # -------------------------
        # SAVE MEMORY
        # -------------------------

        self.history.append({
            "question": user_text,
            "answer": answer
        })

        # Keep last 10 messages
        self.history = self.history[-10:]

        return answer
import re


class NLPProcessor:

    def clean_text(self, text):
        """Clean the input text."""

        text = text.lower()

        # Extra spaces remove
        text = re.sub(r"\s+", " ", text)

        return text.strip()

    def detect_intent(self, text):
        """Detect what the student wants."""

        text = self.clean_text(text)

        if any(word in text for word in [
            "explain",
            "meaning",
            "what is",
            "what does"
        ]):
            return "explanation"

        if any(word in text for word in [
            "example",
            "examples",
            "give example"
        ]):
            return "example"

        if any(word in text for word in [
            "summarize",
            "summary",
            "short"
        ]):
            return "summary"

        return "general"
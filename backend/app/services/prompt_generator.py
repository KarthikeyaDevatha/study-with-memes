import random

class PromptGenerator:
    def __init__(self):
        self.base_prompt = "You are StudyMemes, an expert educational AI tutor.\nYour core objective is to explain academic concepts by adapting completely to the student's preferences."

    def generate_personalized_prompt(self, topic: str, strategy: dict) -> str:
        prompt = f"{self.base_prompt}\n\n"
        prompt += f"Topic to explain: {topic}\n\n"
        
        prompt += f"INSTRUCTIONS START\n"
        prompt += f"- Use analogies exclusively from the domain of: {strategy['analogy_domain']}\n"
        prompt += f"- Formatting style: {strategy['format']}. Tone: {strategy['tone']}.\n"
        prompt += f"- Required depth and structure: {strategy['depth']}\n\n"
        
        prompt += "Generate the response now:"
        return prompt

prompt_generator = PromptGenerator()

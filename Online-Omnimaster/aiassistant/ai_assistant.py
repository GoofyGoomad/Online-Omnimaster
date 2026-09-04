# pyrefly: ignore [missing-import]
from django_ai_assistant import AIAssistant, method_tool
import json

OPENAI_ADMIN_KEY = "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"

class NaviBot(AIAssistant):
    id = "navibot"
    name = "Navigation Bot Helper"
    instructions = "Only help the user with navigating the web application"
    model = "gpt-4o"
    
    def get_instructions(self):
        return "You need to help the user with questions on the website"
    
    """
    @method_tool
    def tell_user(self, information: str):
        
        return json.dumps({
            "want_to_know": information,
        })
    """
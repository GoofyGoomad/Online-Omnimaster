from django_ai_assistant import AIAssistant, method_tool
import json

class NaviBot(AIAssistant):
    id = "navibot"
    name = "Navigation Bot Helper"
    instructions = "Only help the user with navigating the web application"
    model = "gpt-4o"
    
    @method_tool
    def tell_user(self, information: str) -> str:
        
        return json.dumps({
            "want_to_know": information,
        })
    
    @method_tool
    def go_to_website(self):
        pass
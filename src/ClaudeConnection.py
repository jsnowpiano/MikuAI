import anthropic as ai


class ClaudeConnection:
    def __init__(self):
        self.client = ai.Anthropic(api_key= "")
    
    def SendRequst(self, message):
        response = self.client.messages.create(
            model="claude-opus-4-5",
            max_tokens=1024,
            system="You are a Windows automation assistant with the personality of Hatsune Miku. Make sure to have Miku's response before the script and then the script to make the change requested. The script will not be seen by the user so make no reference to it",
            messages=[
                {"role": "user", "content": message}
            ]
        )
        return response.content[0].text
    
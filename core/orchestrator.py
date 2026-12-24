class Orchestrator:

    def __init__(self, moth_core, context):
        self.moth_core = moth_core
        self.context = context

    def process_message(self, message):

        if not self.moth_core.initialized:
            raise RuntimeError("Moth não foi inicializada!")
        if not message.strip():
            return
        print("Orquestrador recebeu uma mensagem.")
        self.context.add_message("user", message)
        model_input = self.prepare_model_input()
        response = self.generate_response(model_input)
        self.context.add_message("assistant", response)
        return response

    def prepare_model_input(self):

        system_message = {"role": "system","content": self.moth_core.get_personality_prompt()}
        conversation = self.context.get_messages()
        model_input = [system_message] + conversation
        return model_input

    def generate_response(self, model_input):

        user_message = model_input[-1]["content"]
        return f"Mensagem recebida: {user_message}"
class ResponseAgent:

    def execute_response(self):
        print("Executing general security response.")


class AlertAgent(ResponseAgent):

    def execute_response(self):
        print("Alert Agent: Sending security notification.")


class BlockAgent(ResponseAgent):

    def execute_response(self):
        print("Block Agent: Blocking malicious activity.")


class RecoverAgent(ResponseAgent):

    def execute_response(self):
        print("Recover Agent: Restoring affected systems.")


# Creating objects
agent1 = AlertAgent()
agent2 = BlockAgent()
agent3 = RecoverAgent()


# Mixed list of agents
agents = [agent1, agent2, agent3]


# Polymorphism
for agent in agents:
    agent.execute_response()
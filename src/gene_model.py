class BiologicalEntity:
    def __init__(self, entity_id, entity_type):
        self.id = entity_id
        self.type = entity_type
        self.current_state = 0.0

    def update_state(self, value):
        self.current_state = value
        print(f"[{self.type}] {self.id} updated to {self.current_state}")
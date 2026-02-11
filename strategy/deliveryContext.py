class DeliveryContext:
    def __init__(self, type_deliver):
        self.type_deliver = type_deliver

    def delivery(self):
        return self.type_deliver.deliver()

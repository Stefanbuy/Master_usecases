#TODO import the api.
#TODO register events.
from mocked_inputs import mocked_inputs
from padle import Padle

class Input_layer():
    def __init__(self,padles,w,h):
        self.seen_ids = set()
        self.mocked_inputs = mocked_inputs(w,h)
        self.clients = self.mocked_inputs.clients
        self.padles : Padle = padles
        self.w = w
        self.h = h
    def get_current_clients(self):
        self.mocked_inputs.update()



        
        #2 padles. 
        #The first is the actual player.
        #the second is the ai.
        #Set padle locations to the locations.
        #TODO ask how to do this.

        if self.padles and self.clients:
            client = self.clients[0]
            padle = self.padles[0]
            padle.update(client.x*self.w,client.y)
#            print(f"{client.x} {client.y}")

#        for client in self.clients:
#            self.seen_ids.add(client.id)
#
#            if client.id not in self.players:
#                self.players[client.id] = Padle()
#
#            self.players[client.id].x = client.x
#            self.players[client.id].y = client.y
            



    def callback_update_phone_position(self):
        pass

    def clickEvent(self):
        pass

    def sendScoreToPadle(self):
        pass
    

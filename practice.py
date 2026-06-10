class FlashCard :
    def __init__(self):
        self.cards=[]
    def add_card(self):
        question = input("Enter question ")
        answer = input("enter answer ")

        card={
            "question":question,
            "answer": answer
        }

        self.cards.append(card)

    def view_cards(self):
        for d in self.cards:                 
            print("Q:", d["question"])
            print("A:", d["answer"])
            print("------")

    def quiz(self):
        pass
        

app = FlashCard()

app.add_card()
app.add_card()
app.add_card()
app.view_cards()
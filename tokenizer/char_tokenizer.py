class CharTokenizer:
    def __init__(self,corpus:str):
        self.id_to_token=["<pad>","<bos>","<eos>","<unk>"]

        for char in corpus:
            if char not in self.id_to_token:
                self.id_to_token.append(char)

        self.token_to_id={
            token:i for i,token in enumerate(self.id_to_token)
        }

    def encode(self,text:str) -> list[int]:
        unk_id = self.token_to_id["<unk>"]

        return [
            self.token_to_id.get(char,unk_id) 
            for char in text
        ]
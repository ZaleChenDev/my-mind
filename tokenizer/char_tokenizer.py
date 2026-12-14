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

    def decode(self,token_ids:list[int]) -> str:
        return "".join(
            self.id_to_token[token_id] for token_id in token_ids
        )

if __name__ == "__main__":
    tokenizer = CharTokenizer("我喜欢学习")

    text = "我喜欢学习"

    ids = tokenizer.encode(text)

    print(tokenizer.id_to_token)
    print(ids)
    print(tokenizer.decode(ids))

    assert tokenizer.decode(ids) == text
    assert tokenizer.encode("我我") == [4, 4]
    assert tokenizer.decode(tokenizer.encode("我爱学习")) == "我<unk>学习"

    print("全部通过")
    
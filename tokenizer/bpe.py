def count_pairs(ids : list[int]) -> dict[tuple[int,int],int]:
    counts = {}

    for i in range(len(ids)-1):
        pair = (ids[i],ids[i+1])

        counts[pair] = counts.get(pair,0)+1

    return counts

def merge_pair(
    ids:list[int],
    pair:tuple[int,int],
    new_id:int,
) -> list[int]:
    result = []

    i=0

    while i<len(ids):
        if i+1 < len(ids) and (ids[i],ids[i+1]) == pair:
            result.append(new_id)
            i+=2
        else:
            result.append(ids[i])
            i+=1

    return result

def train(text:str,num_merges:int):

    ids = list(text.encode("utf-8"))

    rules=[]

    for step in range(num_merges):
        
        counts= count_pairs(ids)

        if not counts:
            break

        pair = max(counts,key=counts.get)

        if counts[pair] <2:
            break

        new_id = 256+step

        rules.append((pair,new_id))

        ids = merge_pair(ids,pair,new_id)

        print(pair,"->",new_id,ids)

    return rules

def encode(text:str,rules) -> list[int]:

    ids = list(text.encode("utf-8"))

    for pair,new_id in rules:
        ids = merge_pair(ids,pair,new_id)

    return ids


if __name__ == "__main__":

    # 测试相邻对统计
    ids = list("abababc".encode("utf-8"))

    counts = count_pairs(ids)

    assert counts[(97, 98)] == 3
    assert counts[(98, 97)] == 2
    assert counts[(98, 99)] == 1

    # 测试合并
    merged = merge_pair(ids, (97, 98), 256)

    assert merged == [256, 256, 256, 99]

    # 测试重叠情况
    assert merge_pair(
        [7, 7, 7], (7, 7), 256
    ) == [256, 7]

    # 训练 BPE
    text = "我喜欢猫，你喜欢狗"

    rules = train(text, 5)

    print("最终规则：", rules)

    # 测试训练结果
    assert encode("喜欢", rules) == [260]

    # 测试新文本
    test_text = "她喜欢茶"

    test_ids = encode(test_text, rules)

    print("新文本：", test_text)
    print("编码结果：", test_ids)

    assert test_ids == [
        229, 165, 185, 260, 232, 140, 182
    ]

    print("全部测试通过")

    text = "我喜欢猫，你喜欢狗"

    rules = train(text, 1)
    print(encode("喜欢", rules))
    rules = train(text, 3)
    print(encode("喜欢", rules))
    rules = train(text, 5)
    print(encode("喜欢", rules))
    rules = train(text, 100)
    print(encode("喜欢", rules))
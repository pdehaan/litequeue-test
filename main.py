import json

from litequeue import LiteQueue


def main():
    q = LiteQueue(":memory:")
    print(f"[before] size={q.qsize()}")

    q.put(json.dumps({"msg": "hello"}))
    q.put(json.dumps({"msg": "world"}))
    q.put(json.dumps({"msg": "foo"}))
    q.put(json.dumps({"msg": "bar"}))

    print(f"[after] size={q.qsize()}")

    while not q.empty():
        task = q.pop()
        data = json.loads(task.data)
        print(f"[{task.message_id}] {data.get('msg')}")
        q.done(task.message_id)


if __name__ == "__main__":
    main()

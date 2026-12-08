import json
import sys
from collections import defaultdict
from zipfile import ZipFile

METADATA = "BUNDLE-METADATA/com.android.tools.build.libraries/dependencies.pb"


def varint(data, at):
    out = 0
    for shift in range(0, 70, 7):
        byte = data[at]
        at += 1
        out |= (byte & 127) << shift
        if byte < 128:
            return out, at
    raise ValueError("invalid varint")


def fields(data):
    result = defaultdict(list)
    at = 0
    while at < len(data):
        key, at = varint(data, at)
        tag, wire = divmod(key, 8)
        if wire == 0:
            value, at = varint(data, at)
        elif wire == 2:
            size, at = varint(data, at)
            if at + size > len(data):
                raise ValueError("truncated field")
            value = data[at:at+size]
            at += size
        elif wire in (1, 5):
            size = 8 if wire == 1 else 4
            if at + size > len(data):
                raise ValueError("truncated fixed-width field")
            value = data[at:at+size]
            at += size
        else:
            raise ValueError(f"unsupported protobuf wire type {wire}")
        result[tag].append(value)
    return result


def indexes(values):
    for value in values:
        if isinstance(value, int):
            yield value
        else:
            at = 0
            while at < len(value):
                index, at = varint(value, at)
                yield index


def trace(data, target):
    top = fields(data)
    names = []
    for entry in top[1]:
        library = fields(entry)
        parts = fields(library[1][0]) if library[1] else {}
        names.append(":".join(parts.get(i, [b""])[0].decode() for i in (1, 2, 5)))

    edges = defaultdict(list)
    for entry in top[2]:
        dependency = fields(entry)
        edges[dependency[1][0] if dependency[1] else 0].extend(indexes(dependency[2]))

    def routes(idx, previous):
        if not 0 <= idx < len(names):
            raise ValueError("out of range library index")
        if idx in previous:
            return
        path = (*previous, idx)
        if names[idx].rsplit(":", 1)[0] == target:
            yield [names[i] for i in path]
        for child in edges[idx]:
            yield from routes(child, path)

    result = {}
    for item in top[3]:
        module = fields(item)
        name = module[1][0].decode()
        result[name] = [route for i in indexes(module[2]) for route in routes(i, ())]
    return {"libraries": len(names), "target": target, "modules": result}


if __name__ == "__main__":
    with ZipFile(sys.argv[1]) as bundle:
        print(json.dumps(trace(bundle.read(METADATA), sys.argv[2]), indent=2))

import json
import sys
from collections import defaultdict
from typing import List, Dict, Any


def load_json(path: str) -> List[Dict[str, Any]]:
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_json(data: List[Dict[str, Any]], path: str) -> None:
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def dedupe(items: List[Dict[str, Any]], key: str = 'id', keep: str = 'first') -> List[Dict[str, Any]]:
    """
    Remove duplicates from items using `key` field as deduplication key.
    - key: 'id'|'name'|'images'|'full'
    - keep: 'first'|'last'
    Returns deduplicated list preserving order (first/last).
    """
    seen = {}
    result = []

    def make_key(item: Dict[str, Any]):
        if key == 'full':
            return json.dumps(item, sort_keys=True)
        return item.get(key)

    if keep == 'first':
        for it in items:
            k = make_key(it)
            if k not in seen:
                seen[k] = True
                result.append(it)
    else:  # keep last
        temp = {}
        order = []
        for it in items:
            k = make_key(it)
            if k not in temp:
                order.append(k)
            temp[k] = it
        # return in order of first appearance but items replaced by last occurrence
        for k in order:
            result.append(temp[k])

    return result


def find_duplicates(items: List[Dict[str, Any]], key: str = 'id'):
    groups = defaultdict(list)
    for it in items:
        groups[it.get(key)].append(it)
    # return only keys with more than one item
    return {k: v for k, v in groups.items() if len(v) > 1}


def main():
    inp = sys.argv[1] if len(sys.argv) > 1 else 'productos_filtrados.json'
    out = sys.argv[2] if len(sys.argv) > 2 else 'productos_filtrados_unique.json'
    key = sys.argv[3] if len(sys.argv) > 3 else 'id'  # id|name|images|full
    keep = sys.argv[4] if len(sys.argv) > 4 else 'first'  # first|last

    items = load_json(inp)
    print(f'Loaded {len(items)} items from {inp}')

    dups = find_duplicates(items, key)
    print(f'Found {len(dups)} duplicate keys by "{key}"')
    if len(dups) > 0:
        sample_keys = list(dups.keys())[:5]
        print('Sample duplicate keys:', sample_keys)

    deduped = dedupe(items, key=key, keep=keep)
    print(f'Deduped: {len(deduped)} items (kept {keep})')
    save_json(deduped, out)
    print(f'Saved deduped file to {out}')


if __name__ == '__main__':
    main()

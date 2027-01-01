"""只打包按接收端规则核验过的文件，传输前再按相同规则解包比对。"""
import os
import sys
import zipfile
from pathlib import Path

from studio_publish import MARK, first_only, fingerprint, health_paths, need, read_tree, unpack


def mark_entry(root, flag):
    # 先完成 Workbox 预缓存，再写入不可见的版本标识，避免改变离线脚本的修订号。
    if not os.path.lexists(flag):
        return
    mark = b'    ' + MARK + b'\n'
    need(flag.resolve() == flag and flag.is_file() and flag.read_bytes() == MARK + b'\n')
    files = read_tree(root)
    anchor = b'    <meta charset="UTF-8" />\n'
    html = files['index.html'].replace(anchor, anchor + mark, 1)
    need(first_only(files, {**files, 'index.html': html}))
    (root / 'index.html').write_bytes(html)
    need(first_only(files, read_tree(root)))


def initial_packet(files):
    return {'index.html': files['index.html'], 'studio-tree.sha256.txt': fingerprint(files).encode()}


def write_packet(dest, files):
    with zipfile.ZipFile(dest, 'x', zipfile.ZIP_STORED) as out:
        for name, data in sorted(files.items()):
            out.writestr(name, data)
    with dest.open('rb') as stream:
        need(unpack(stream) == files)


def pack(root, dest, key, initial=None):
    files = read_tree(root)
    health_paths(files, [['/', 'index.html']], key == 'forest')
    write_packet(dest, files)
    if initial is not None:
        write_packet(initial, initial_packet(files))
    print('package', key, len(files), sum(map(len, files.values())), fingerprint(files))


if __name__ == '__main__':
    mark_entry(Path(sys.argv[1]).absolute(), Path('brand/studio-deploy.html').absolute())
    pack(Path(sys.argv[1]).absolute(), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4]) if len(sys.argv) == 5 else None)

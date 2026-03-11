#!/usr/bin/env python3
"""rofi_dmenu - Dmenu-style selector for terminal. Zero deps."""
import sys
def main():
    prompt=sys.argv[sys.argv.index('-p')+1] if '-p' in sys.argv else 'Select'
    items=[l.strip() for l in sys.stdin if l.strip()]
    for i,item in enumerate(items,1):print(f'  {i:3d}) {item}')
    try:
        choice=input(f'\n{prompt} [1-{len(items)}]: ').strip()
        idx=int(choice)-1
        if 0<=idx<len(items):print(items[idx])
        else:sys.exit(1)
    except(ValueError,EOFError):sys.exit(1)
if __name__=='__main__':main()

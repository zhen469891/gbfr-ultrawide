"""Verify the supported executable's camera call chain and state instructions."""
import argparse
import struct
from pathlib import Path

def validate(path):
    data=path.read_bytes(); pe=struct.unpack_from('<I',data,0x3c)[0]
    assert data[pe:pe+4]==b'PE\0\0', 'Invalid PE'
    machine,nsec,stamp=struct.unpack_from('<HHI',data,pe+4)
    opt=pe+24; size=struct.unpack_from('<H',data,pe+20)[0]
    builds={
        0x6A7DA26E: (0x7C23820,0x68C730,0x68CC67,0x54BBB58,0x941C00,0x941ED6,0x941F77,0x941F84),
        0x6A8EC59E: (0x7C24860,0x68CB00,0x68D037,0x54BCB58,0x941FE0,0x9422B6,0x942357,0x942364),
    }
    assert machine==0x8664 and stamp in builds, 'Unsupported executable build'
    main,writer,eye,vtable,update,state_read,exit_read,state_clear=builds[stamp]
    sections=[]
    for i in range(nsec):
        o=opt+size+i*40
        vs,va,rawsize,raw=struct.unpack_from('<IIII',data,o+8)
        sections.append((va,rawsize,raw))
    def at(r,n):
        for va,sz,raw in sections:
            if va<=r and r+n<=va+sz: return data[raw+r-va:raw+r-va+n]
        raise ValueError('RVA outside file-backed section')
    # Verify all ten argument-load/call instruction pairs, derive the primary view.
    views=[]
    for i in range(10):
        r=0x22ADA9+i*12; b=at(r,12)
        assert b[:3]==bytes.fromhex('48 8d 0d') and b[7]==0xe8
        views.append(r+7+struct.unpack_from('<i',b,3)[0])
        assert r+12+struct.unpack_from('<i',b,8)[0]==writer
    assert len(set(views))==10 and views[0]==main
    assert at(writer,22)==bytes.fromhex('56 53 48 81 ec 88 00 00 00 c5 f8 29 74 24 70 80 b9 c0 00 00 00 00')
    assert at(eye,10)==bytes.fromhex('c5 f8 29 46 10 c5 f8 29 4e 20')
    image_base=struct.unpack_from('<Q',data,opt+24)[0]
    assert struct.unpack('<Q',at(vtable+0x20,8))[0]-image_base==update
    assert at(writer+0x22,3)==bytes.fromhex('ff 50 20')
    assert at(update+0x124,5)==bytes.fromhex('e9 07 00 00 00')
    assert at(state_read,7)==bytes.fromhex('83 be b8 00 00 00 00')
    assert at(exit_read,7)==bytes.fromhex('83 be b8 00 00 00 00')
    assert at(state_clear,10)==bytes.fromhex('c7 86 b8 00 00 00 00 00 00 00')
    return views[0],stamp


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('executable',type=Path)
    args=parser.parse_args()
    view,stamp=validate(args.executable)
    print(f'PASS: PE {stamp:#x}; primary view {view:#x}; ten view calls; virtual update; state reads/clear; eye store')

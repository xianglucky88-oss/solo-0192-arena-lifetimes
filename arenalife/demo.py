from .advanced_demo import (
    preserve_pinned,
    relocate_weighted,
    prove_capacity,
    bound_layout_search,
)
from .audit import audit
from .choose import compare as strategies
from .events import Access
from .footprint import footprints
from .lifetime import Lifetime
from .planner import plan
from .replay import replay as play
from .reshape import retime
from .revision import movement
from .slack import slack
from .summary import summary

T=(Lifetime('left',0,2,12,4),Lifetime('right',2,5,8,4),Lifetime('hold',1,4,7,8))

def reuse():
    result=plan(T)
    addresses={p.tensor.name:p.offset for p in result.placements}
    assert addresses['left']==addresses['right'] and audit(T,result)
    return addresses

def alignment():
    result=plan(T)
    assert footprints(result.placements)=={'default':23}
    return footprints(result.placements)

def budget():
    result=plan(T,{'default':19})
    assert result.missed==('hold',) and dict(result.lower)=={'default':19} and audit(T,result,{'default':19},False)
    return result.missed

def replay():
    result=plan(T)
    assert tuple(play(result,[Access(2,'right',1,2)]))==(('default',1,2),)
    try:
        tuple(play(result,[Access(2,'left',0,1)]))
    except ValueError:
        return 'expired read rejected'
    raise AssertionError('expired read accepted')

def compare():
    results=strategies(T)
    assert all(audit(T,p) for _,p in results)
    changed=retime(T,{'right':(0,5)})
    assert movement(plan(T),plan(changed))
    return results[0][0]

def groups():
    values=T+(Lifetime('peer',0,4,5,pool='peer'),)
    result=plan(values)
    assert summary(result)['joint_live']==(24,1) and slack(result,{'peer':9})=={'peer':4}
    return summary(result)


WORKFLOWS = {
    'preserve_pinned': preserve_pinned,
    'relocate_weighted': relocate_weighted,
    'prove_capacity': prove_capacity,
    'bound_layout_search': bound_layout_search,

    'reuse': reuse,
    'alignment': alignment,
    'budget': budget,
    'replay': replay,
    'compare': compare,
    'groups': groups,
}


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workflow', choices=tuple(WORKFLOWS) + ('all',))
    args = parser.parse_args()
    selected = WORKFLOWS if args.workflow == 'all' else (args.workflow,)
    for name in selected:
        WORKFLOWS[name]()
        print(f'OK {name}')


if __name__ == '__main__':
    main()

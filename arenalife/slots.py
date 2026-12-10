from .alignment import align

def candidates(intervals,size,alignment):
    end=0
    for start,stop in intervals:
        offset=align(end,alignment)
        if offset+size<=start:
            yield offset,start-offset-size
        end=stop
    yield align(end,alignment),None

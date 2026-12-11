import os


def main():
    name = os.listdir('/input')[0]
    data = open('/input/' + name, 'rb').read().split()
    n = int(data[0])
    m = int(data[1])
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        nums = list(map(int, data))
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()
        par = list(range(n))
        sz = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    open('/output/' + name[:-3] + '.out', 'w').write(str(ans))


main()

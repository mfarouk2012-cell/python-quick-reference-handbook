def scaled(w, h, *, scale=1):
    return w * h * scale

dims = (3, 4)
opts = {"scale": 2}
print(scaled(*dims, **opts))
print(scaled(3, 4, scale=2))

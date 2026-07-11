def zoj_ya_fard(adad):
    if adad % 2 == 0:
        return"عدد زوج است۱"
    else:
        return"عدد فرد است۱"
    
#تست
print(zoj_ya_fard(4))
#زوج
print(zoj_ya_fard(7))
#فرد
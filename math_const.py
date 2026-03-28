#!/usr/bin/env python3
"""Mathematical constants — compute pi, e, phi to many digits."""
import sys
from decimal import Decimal, getcontext
def compute_pi(digits=50):
    getcontext().prec=digits+10
    C=Decimal(426880)*Decimal(10005).sqrt(); K=Decimal(0); M=Decimal(1); X=Decimal(1); L=Decimal(13591409); S=L
    for i in range(1,digits):
        M=M*(K**3-16*K)/(i**3); K+=1; L+=545140134; X*=-262537412640768000; S+=Decimal(M*L)/X
    return str(C/S)[:digits+1]
def compute_e(digits=50):
    getcontext().prec=digits+10
    e=Decimal(0); f=Decimal(1)
    for i in range(digits*3):
        e+=Decimal(1)/f; f*=(i+1)
    return str(e)[:digits+1]
def compute_phi(digits=50):
    getcontext().prec=digits+10
    return str((Decimal(1)+Decimal(5).sqrt())/2)[:digits+1]
def cli():
    digits=int(sys.argv[2]) if len(sys.argv)>2 else 50
    const=sys.argv[1] if len(sys.argv)>1 else "pi"
    if const=="pi": print(f"  π = {compute_pi(digits)}")
    elif const=="e": print(f"  e = {compute_e(digits)}")
    elif const=="phi": print(f"  φ = {compute_phi(digits)}")
    elif const=="all":
        print(f"  π = {compute_pi(digits)}"); print(f"  e = {compute_e(digits)}"); print(f"  φ = {compute_phi(digits)}")
if __name__=="__main__": cli()

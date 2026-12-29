      /* [tunnel] cars and tunnels (variants 1-4): a car drives into the bore, darkens fragment by fragment as it goes in, and is hidden once it is wholly behind the
         end cap. Through a hill with portals on both sides it comes out of the far portal after the time the hill takes to cross; through a single portal it comes
         back out of the same one in the other lane after the same out-and-back time. Nothing of a car is ever drawn deeper than the cap. */
      const TUNI=TV?TUNP:[];
      const tunPair=(c,d)=>{const n=nb(c,d);if(!n||isRd(n))return null;const c2=C[n.i+DIR[d][0]]?.[n.j+DIR[d][1]];return c2&&c2.t==='road'&&TUNI.some(p=>p.c===c2&&p.a===-DIR[d][0]&&p.b===-DIR[d][1])?c2:null};
      const tunOut=car=>{const sg=car.seg;if(!TUNI.length)return false;
        if(car.thru){const c2=car.thru,d=car.thruD;car.thru=null;car.seg=segOf(c2,d,choose(c2,d));return true}
        const d=car.outD,c=sg.c;if(d==null||!nb(c,d)||!TUNI.some(p=>p.c===c&&p.a===DIR[d][0]&&p.b===DIR[d][1]))return false;
        const din=opp(d);if(CARS.some(o=>o!==car&&o.seg.kind==='in'&&o.seg.c===c&&o.inD===din)){car.s=sg.len;return true}
        const s2=segOf(c,din,choose(c,din)),h=DIR[din];car.seg=line([s2.E[0]-h[0]*1.1,s2.E[1]-h[1]*1.1],s2.E,c,'in');car.next=s2;car.inD=din;return true};
      /* per frame: the portal a car is at (the one it is least deep into, within the bore's width), its darkening, and whether it shows at all */
      const tunCar=cs=>{const P=cs.car.position;let best=null,bd=1e9,bin=false;for(const p of TUNI){const ax=p.a,az=p.b,dd=(P.x-p.x)*ax+(P.z-p.z)*az,lat=Math.abs((P.x-p.x)*az-(P.z-p.z)*ax);if(!(lat<.45&&dd>-1.2&&dd<1.4))continue;
        /* a portal whose bore holds the car (inside its width, past its mouth) wins over one the car merely passes beside */const inb=dd>0&&lat<.33;if(inb&&!bin||inb===bin&&dd<bd){bd=dd;best=p;bin=inb}}
        const U=cs.U;if(!U)return;if(!best){U.uTn.value=0;cs.car.children.forEach(o=>{if(o.isSprite)o.visible=true});return}
        U.uTO.value.set(best.x,best.ty,best.z);U.uTD.value.set(best.a,0,best.b);U.uTa.value=best.oF;U.uTb.value=best.thru?best.oB:Math.min(best.oF-.08,best.oB+.3);U.uTn.value=1;
        /* gone once its front reaches the end cap (by then it is wholly dark); a car coming out shows from the same place */if(!best.thru&&bd>-best.oB-.19)cs.car.visible=false;
        /* head lamps show only on a car facing out of the bore (or still outside it); tail lamps always */
        const out=cs.p.hx*best.a+cs.p.hz*best.b<0;cs.car.children.forEach(o=>{if(o.isSprite)o.visible=o.userData.tail||out||bd<-best.oF})};

      /* [newparts] the level crossing for cars (fixed only). The track's centre P and direction (hx,hz) come from the station.
         D: how far the car's centre is from the track along its heading. Hold with the centre .592-.642 before the track (front .412-.462, at the stop line beyond the approach ramp)
         while the warning is on or the gates are not fully up, or while there is no room beyond the crossing (a car ahead in the lane within 1.9),
         or while the light of the junction just beyond is not green / the junction is taken. A car with its body over the track (|D| < .42) does not stop for lights. */
      const NPxq=c=>{const p=c.p,r={hold:false,on:false};if(!p)return r;for(const X of XING){const dx=X.P.x-p.x,dz=X.P.z-p.z,D=dx*p.hx+dz*p.hz,lat=Math.abs(dx*p.hz-dz*p.hx),par=Math.abs(p.hx*X.hx+p.hz*X.hz);if(par>.4||lat>.55)continue;
          if(Math.abs(D)<.42)r.on=true;if(!(D>.592&&D<.642))continue;
          if(X.warn||!X.up){r.hold=true;continue}
          if(CARS.some(o=>{if(o===c||!o.p||!o.p.vis||o.p.hx*p.hx+o.p.hz*p.hz<.5)return false;const ex=o.p.x-p.x,ez=o.p.z-p.z,al=ex*p.hx+ez*p.hz,la=Math.abs(ex*p.hz-ez*p.hx);return al>0&&al<1.9&&la<.15})){r.hold=true;continue}
          const qx=X.P.x+p.hx*.75,qz=X.P.z+p.hz*.75,n=C[Math.floor(qx+N/2)]?.[Math.floor(qz+N/2)];if(n){const a=Math.abs(p.hx)>.5?'i':'j';if(SIG.has(n)&&LS[a]!=='g'){r.hold=true;continue}if(XR.has(n)&&CARS.some(o=>o!==c&&o.seg.c===n&&!o.seg.kind)){r.hold=true;continue}}}
        return r};

    /* [plots] no plant ever stands on a flight of steps. The plan footprint of every flight: a forecourt's broad flight (the whole lot, with its cheek walls),
       a flight between two levels of open ground (LSTAIR: its treads and stone cheeks, out from the face into the lower lot) and a flight along a terrace wall
       with its landing (STAIRS: in the street and in the wall's notch). A plant (grass tuft, tree, flower, field blossom) whose foot, a disc of radius r, touches
       one is not drawn; every random draw is still made, so nothing else in the town moves */
    var STP_;function onSteps(x,z,r){/*@pg*/
      if(!STP_){STP_=[];const R=(x0,x1,z0,z1)=>STP_.push([Math.min(x0,x1),Math.max(x0,x1),Math.min(z0,z1),Math.max(z0,z1)]);
        L.all.forEach(c=>{if(!c.fst)return;const x0=WX(c.i)+.5,z0=WX(c.j)+.5;R(x0-.52,x0+.52,z0-.52,z0+.52)});
        LSTAIR.forEach(({c,a,b,zp})=>{const n=C[c.i+a]?.[c.j+b];if(!n)return;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,d=.5+Math.max(4,Math.ceil((topY(c)-topY(n))/.04))*.045+.002,w=(zp?.354:.46)/2+.036;
          if(a)R(x0+a*.5,x0+a*d,z0-w,z0+w);else R(x0-w,x0+w,z0+b*.5,z0+b*d)});
        STAIRS.forEach((e,c)=>{if(typeof c!=='object'||!wallAt(c,e.a,e.b))return;const {a,b}=e,f=flight(c,a,b,e);if(f.skip)return;
          const NB=nbOf(c,a,b),x0=WX(c.i)+.5,z0=WX(c.j)+.5,p0=.5-NB,p1=Math.max(.5,.645-NB),us=[f.uTop-f.sg*f.Lr,f.uTop].concat(e.mid?[f.uF,.47*f.sg]:[]),u0=Math.min(...us)-.002,u1=Math.max(...us)+.002;
          if(a)R(x0+a*p0,x0+a*p1,z0+u0,z0+u1);else R(x0+u0,x0+u1,z0+b*p0,z0+b*p1)})}
      for(const [x0,x1,z0,z1] of STP_){const dx=Math.max(x0-x,0,x-x1),dz=Math.max(z0-z,0,z-z1);if(dx*dx+dz*dz<r*r)return true}return false}

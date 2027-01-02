        if(!winter){/* moored: up to three boats side by side, bows to the pier, along either side of it as far as there is water 3 cm deep under the whole hull; then two boats out on the lake, half a lap apart */
          const BC=['#d9553f','#2f7f6f','#e0a43a','#3d6fa8'],moor=[];
          const open=[1,-1];for(let k=0;k<3&&moor.length<3;k++)for(const e of [1,-1]){if(!open.includes(e)||moor.length>=3)continue;const s=len-.1-k*.145,nx=-uz*e,nz=ux*e,x=rx+ux*s+nx*.245,z=rz+uz*s+nz*.245;
            if(s<.15||![-.17,.17].every(a=>[-.066,.066].every(b=>hAt(x+nx*a+ux*b,z+nz*a+uz*b)<wy-.03))){open.splice(open.indexOf(e),1);continue}moor.push([x,z,Math.atan2(nz,-nx)])}
          moor.forEach(([x,z,yw],k)=>rowBoat(x,z,yw,BC[k],k+1,k*1.7,null));
          const tx2=rx+ux*(len+.18),tz2=rz+uz*(len+.18),dP=(x,z)=>{const vx=tx2-rx,vz=tz2-rz,f=Math.max(0,Math.min(1,((x-rx)*vx+(z-rz)*vz)/(vx*vx+vz*vz)));return Math.hypot(x-rx-vx*f,z-rz-vz*f)},
            way=lap((x,z)=>dP(x,z)>.39&&moor.every(([mx,mz])=>Math.hypot(x-mx,z-mz)>.5));
          if(way)@@OUT@@}

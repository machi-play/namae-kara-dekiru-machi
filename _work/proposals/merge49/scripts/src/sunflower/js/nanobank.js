{at:'@AT@',n:@N@,
      /* 菜の花 along a river bank (after the 河川敷 of 千葉・横浜): a strip of plants about chest high on a person in three loose rows, each plant as in the field
         (nanoPlant: bluish-green leaves low on the stem, a rounded raceme of small yellow flowers on top); in summer only green seed stalks, none in autumn and winter */
      draw(s,x0,ty,z0,q){[.1,.18,.26].flatMap(i=>gdnRow(s,x0,z0,i,9,.8,.03)).forEach(([x,z])=>{for(let m=0;m<2;m++)nanoPlant(x+(q()-.5)*.07,ty,z+(q()-.5)*.07,q)})}}

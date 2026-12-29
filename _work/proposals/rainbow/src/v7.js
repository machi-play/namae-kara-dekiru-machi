      /* 島のうしろの空 (fixed): a large bow standing for good beyond the island's far corner as seen from the first view, facing it, its feet going down past the island's sides
         and fading into the haze below it. Seen from behind (turned round, where it would hang in front of the town) it fades out, as a real rainbow shows only with the sun at one's back */
      const F=N*.56,Db=N*.76*Math.SQRT1_2;const m=arc(F,F,F*.065,0,Math.PI,(x,y)=>ss(y,N*.06,N*.3));m.renderOrder=-1;fixd(m,-Db,WY-N*.36,-Db,true)}

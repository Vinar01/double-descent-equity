// Run this source in the Artifact Session JavaScript runtime.
// It creates native editable text, tables and charts. Speaker notes carry the full manuscript.
var studyRoot = '/Users/evi/Documents/ChatGPT/Double Descent';
var studyFS = await import('node:fs/promises');
var studyContent = JSON.parse(await studyFS.readFile(studyRoot+'/presentations/study_deck.json','utf8'));
var studyEvidence = JSON.parse(await studyFS.readFile(studyRoot+'/presentations/study_evidence.json','utf8'));
var studyColors = ['#1C6279','#B95C38','#697C41'];
function studyText(slide,name,text,left,top,width,height,size,color,bold=false){
 const shape=slide.shapes.add({geometry:'textbox',name,position:{left,top,width,height},fill:'none',line:{style:'solid',fill:'none',width:0}});
 shape.text=text;
 shape.text.style={typeface:'Arial',fontSize:size+'pt',color,bold,insets:0,autoFit:'none',verticalAlignment:'top',wrap:'square'};
 return shape;
}
function studySlide(presentation,d,index){
 const slide=presentation.slides.add({width:1280,height:720});
 slide.background.fill='#F7F6F2';
 if(index===0){
  studyText(slide,d.id+'-title',d.title,64,90,1152,170,42,'#152D44',true);
  studyText(slide,d.id+'-subtitle',d.lines.join('\n'),64,320,1110,190,24,'#33475B');
 }else{
  studyText(slide,d.id+'-chapter',d.section.replace(/^Part \d+\. /,''),64,36,1150,32,13,'#1C6279',true);
  studyText(slide,d.id+'-title',d.title,64,88,1152,112,d.title.length>64?30:32,'#152D44',true);
  const evidence=studyEvidence[d.title];
  if(!evidence){
   const box=studyText(slide,d.id+'-body','',64,232,1138,375,23,'#263B4C');
   box.text=d.lines.map(line=>({runs:[{run:line}],spaceAfter:18*100}));
  }else if(evidence.kind==='chart'){
   const ch=slide.charts.add(evidence.chartType,{
    position:{left:62,top:211,width:1150,height:374},
    categories:evidence.categories,
    lineOptions:{smooth:false},
    series:evidence.series.map((s,i)=>({...s,smooth:false,fill:studyColors[i%3],line:{style:'solid',fill:studyColors[i%3],width:3},marker:{symbol:'circle',size:6}})),
    hasLegend:evidence.series.length>1,
    legend:{position:'bottom',overlay:false,textStyle:{typeface:'Arial',fontSize:19,fill:'#263B4C'}},
    barOptions:{direction:'column',grouping:'clustered',gapWidth:90},
    xAxis:{textStyle:{typeface:'Arial',fontSize:20,fill:'#263B4C'},line:{fill:'#B5BDBF',width:1},majorGridlines:null},
    yAxis:{title:{text:evidence.ytitle,textStyle:{typeface:'Arial',fontSize:20,fill:'#263B4C'}},textStyle:{typeface:'Arial',fontSize:20,fill:'#263B4C'},numberFormatCode:'0.00',majorGridlines:{fill:'#DADFD9',width:1}},
    chartFill:'#F7F6F2',plotAreaFill:'#F7F6F2',chartLine:{fill:'none',width:0},plotAreaLine:{fill:'none',width:0}
   });
   studyText(slide,d.id+'-chart-caption',evidence.caption,68,604,1130,60,17,'#33475B');
  }else{
   const rows=evidence.values.length,cols=evidence.values[0].length;
   const table=slide.tables.add({rows,columns:cols,left:64,top:220,width:1152,height:Math.min(365,rows*62),values:evidence.values,columnWidths:cols===3?[430,340,382]:undefined});
   for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){
    const cell=table.getCell(r,c);
    cell.fill=r===0?'#152D44':r%2?'#F7F6F2':'#EAEDE6';
    cell.text.style={typeface:'Arial',fontSize:(cols===3&&d.title==='Comparison of the research claims'?18:20)+'pt',color:r===0?'#FFFFFF':'#263B4C',bold:r===0,insets:{left:12,right:8,top:9,bottom:6}};
   }
   studyText(slide,d.id+'-table-caption',evidence.caption,68,610,1130,58,17,'#33475B');
  }
  studyText(slide,d.id+'-footer','Double descent study course  ·  '+d.id+' / '+studyContent.slides.length,64,680,1040,24,11,'#65747A');
 }
 slide.speakerNotes.text=d.notes_full;
 return slide;
}

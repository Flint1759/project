
const saveImage = document.getElementById('save-image');
const {order, names, payment, slots} = JSON.parse(document.getElementById('receipt-data').textContent);

function drawReceipt() {
    const paper = document.createElement('canvas');
    const pen = paper.getContext('2d');
    const ink = '#12392e', green = '#107249', muted = '#50685f', lime = '#d3fc85';
    const money = value => new Intl.NumberFormat('en-US').format(value) + ' ₸';
    const font = (size,weight) => pen.font = weight+' '+size+'px Manrope, Arial, sans-serif';
    const text = (value,x,y,size=26,color=ink,weight=650,align='left',width=850) => {
        font(size,weight);
        pen.fillStyle=color;
        pen.textAlign=align;
        pen.fillText(value,x,y,width);
    };
    function box(x,y,w,h,r,color) {
        pen.fillStyle=color;
        pen.beginPath();
        pen.roundRect(x,y,w,h,r);
        pen.fill();
    }

    font(26,650);
    const address=[''];
    for(const ch of 'Almaty, '+order.address.street) {
        if(pen.measureText(address.at(-1)+ch).width>810) address.push('');
        address[address.length-1]+=ch;
    }
    const offset=(address.length-1)*36;
    paper.width=1000;
    paper.height=3170+offset;
    pen.fillStyle='#e1f0dd';
    pen.fillRect(0,0,1000,paper.height);
    box(32,32,936,paper.height-64,34,'white');
    const fill=pen.createLinearGradient(32,0,968,300);
    fill.addColorStop(0,'#063c30');
    fill.addColorStop(1,'#228750');
    box(32,32,936,298,34,fill);
    box(32,280,936,50,0,fill);
    text('Grove',85,121,62,'white',800);
    text('WEEKLY MEAL DELIVERY',88,171,22,lime,800);
    const paid=order.method!=='cash';
    box(675,73,240,64,32,lime);
    text(paid?'PAID':'PAY ON DELIVERY',795,115,24,ink,800,'center',210);
    text('Order #'+order.id,88,271,31,'white',750);
    text(order.created,912,271,26,'white',600,'right');
    text('DELIVERY ADDRESS',88,393,21,green,800);
    address.forEach((line,i)=>text(line,88,435+i*36));
    pen.translate(0,offset);
    text('7 days   /   '+order.people+' '+(order.people===1?'person':'people')+'   /   '+order.people*28+' meals',88,500,25);
    text(payment,912,500,26,green,800,'right');
    text('Almaty time (UTC+5)   ·   Prices include all portions',88,548,23,muted);
    order.days.forEach((day,i)=>{
        const y=594+i*314;
        const stamp=new Date((order.times[i]+5*3600)*1000);
        const date=stamp.toLocaleDateString('en-GB',{timeZone:'UTC',dateStyle:'medium'});
        const total=day.meals.reduce((sum,m)=>sum+m.price*order.people,0);
        box(66,y,868,70,18,'#edf7e6');
        text('Day '+(i+1),88,y+46,28,green,800);
        text(date+'   ·   '+stamp.toISOString().slice(11,16),248,y+45,24,ink);
        text(money(total),912,y+46,28,green,800,'right');
        day.meals.forEach((m,j)=>{
            const line=y+119+j*51;
            text(slots[j],88,line,21,muted);
            text(m.name||names[m.id],248,line,25,ink,700,'left',383);
            text('×'+m.size,654,line,22,muted);
            text(money(m.price*order.people),912,line,25,ink,700,'right');
        });
    });
    pen.strokeStyle='#c2d5c4';
    pen.lineWidth=3;
    pen.setLineDash([10,10]);
    pen.beginPath();pen.moveTo(65,2795);pen.lineTo(935,2795);pen.stroke();
    for(const x of [32,968]){
        pen.fillStyle='#e1f0dd';pen.beginPath();pen.arc(x,2795,24,0,Math.PI*2);pen.fill();
    }
    text('Delivery',88,2860,26,muted);
    text('Included',912,2860,26,green,750,'right');
    box(66,2894,868,112,22,ink);
    text(paid?'Total paid':'Total due',96,2966,32,'white',800);
    text(money(order.total),904,2969,46,lime,800,'right');
    text('Thank you for choosing Grove!',500,3065,28,ink,800,'center');
    text('Simulated purchase  ·  No money transferred  ·  Not a fiscal receipt',500,3107,20,muted,600,'center');
    return paper;
}

saveImage.onclick = async () => {
    saveImage.disabled=true;
    try {
        await document.fonts.ready;
        const image=await new Promise(resolve=>drawReceipt().toBlob(resolve,'image/png'));
        const link=document.createElement('a');
        link.href=URL.createObjectURL(image);
        link.download='Grove-'+order.id+'.png';
        link.click();
        setTimeout(()=>URL.revokeObjectURL(link.href),60000);
    } catch {
        alert('Could not create the receipt. Try again in an updated browser.');
    } finally {
        saveImage.disabled=false;
    }
};

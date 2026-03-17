window.addEventListener('DOMContentLoaded',()=>{
  const btn=document.getElementById("convert-btn");
  const res=document.getElementById("output");
  btn.addEventListener("click",()=>{
    const input=document.getElementById("number").value;
    let num=Number(input);
    if(input===""){
      res.textContent="Please enter a valid number";
    }
    else if(num>3999){
      res.textContent="Please enter a number less than or equal to 3999.";
    }
    else if(num<1){
      res.textContent="Please enter a number greater than or equal to 1.";
    }
    else{
      res.textContent=converter(input);
    }
    function converter(input){
      let nouv="";
      let a=Math.floor(num/1000);
      let b=Math.floor((num%1000)/100);
      let e=Math.floor((num%100)/10);
      let f=num%10;
      for (let i=0;i<a;i++){
        nouv=nouv+"M";
      }
      switch(b){
        case 9:
          nouv=nouv+"CM";
          break;
        case 8:
          nouv=nouv+"DCCC";
          break;
        case 7:
          nouv=nouv+"DCC";
          break;
        case 6:
          nouv=nouv+"DC";
          break;
        case 5:
          nouv=nouv+"D";
          break;
        case 4:
          nouv=nouv+"CD";
          break;
        case 3:
          nouv=nouv+"CCC";
          break;
        case 2:
          nouv=nouv+"CC";
          break;
        case 1:
          nouv=nouv+"C";
          break;
      }
      switch(e){
        case 9:
          nouv=nouv+"XC";
          break;
        case 8:
          nouv=nouv+"LXXX";
          break;
        case 7:
          nouv=nouv+"LXX";
          break;
        case 6:
          nouv=nouv+"LX";
          break;
        case 5:
          nouv=nouv+"L";
          break;
        case 4:
          nouv=nouv+"XL";
          break;
        case 3:
          nouv=nouv+"XXX";
          break;
        case 2:
          nouv=nouv+"XX";
          break;
        case 1:
          nouv=nouv+"X";
          break;
      }
      switch(f){
        case 9:
          nouv=nouv+"IX";
          break;
        case 8:
          nouv=nouv+"VIII";
          break;
        case 7:
          nouv=nouv+"VII";
          break;
        case 6:
          nouv=nouv+"VI";
          break;
        case 5:
          nouv=nouv+"V";
          break;
        case 4:
          nouv=nouv+"IV";
          break;
        case 3:
          nouv=nouv+"III";
          break;
        case 2:
          nouv=nouv+"II";
          break;
        case 1:
          nouv=nouv+"I";
          break;
      }
      return nouv;
    }
  })
})
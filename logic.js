const price=+v.price, selected=data.find(r=>r.area===v.area), cash=r=>r.after_charge_pct-r.gross_pct*v.lost/12-v.cost
const debt=rate=>rate===0 ? v.ltv/v.years : 12*v.ltv*(rate/1200)/(-Math.expm1(-12*v.years*Math.log1p(rate/1200)))
const annual=debt(+v.rate), net=r=>price*(cash(r)-annual)/100
let low=0,high=100
for(let i=0;i<56;i++){const mid=(low+high)/2;if(debt(mid)>cash(selected)) high=mid;else low=mid}
view([['Annual balance · AED',f(net(selected))],['Break-even rate',cash(selected)<debt(0)?'Below cost at 0%':pct(low)],['Areas covering payment',data.filter(r=>net(r)>=0).length+' / '+data.length]],
 'Annual payments of AED '+f(price*annual/100)+' include principal and interest. The annual service charge remains due in full. Negative balances mean a shortfall. Loan shares are examples. Investment ceilings are 60% for expatriates and 65% for UAE nationals under the cited rules. No indication of bank approval or individual return.',
 ['Area','Buildings','Cash before loan · AED','Annual balance · AED'],data.map(r=>[r.area,r.buildings,f(price*cash(r)/100),f(net(r))]),v.area)

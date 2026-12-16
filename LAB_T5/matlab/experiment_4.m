function experiment_4(out)
[m,p]=startlab(4,[194 124 134 10 270 120 145 311 278 279]);
b=delaycode(m,270,265);
for d=[0 2]
 set_param(b,'DelayLength',num2str(d));
 rng(53); o=sim(m,'ReturnWorkspaceOutputs','on');
 [tx,t]=val(o,194); rx=val(o,124); iq=val(o,134);
 c1=val(o,10); c2=val(o,270); before=val(o,145); after=val(o,120);
 ber=val(o,311); lost=val(o,311,2);
 disp([d size(tx) size(rx) ber(:,end)' lost(:,end)']);
 disp([unique(c1)' unique(c2)']);
 save(sprintf('../four%d.mat',d),'tx','rx','iq','c1','c2','before','after','ber','lost','p','t','d','-v7');
end
end

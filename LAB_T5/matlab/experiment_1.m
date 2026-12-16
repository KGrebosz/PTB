function experiment_1(out)
[m,p]=startlab(1,[1 69 4 10 15]);
for r=[100 20;300 20;300 30;300 60]'
 p.symbolRate=r(1)*1000; p.dataRate=r(2)*1000;
 p.SF=p.symbolRate/p.dataRate; p.codeSampleTime=1/p.symbolRate;
 p.samplesPerFrame=p.frameSize*p.SF;
 assignin('base','p',p);
 o=sim(m,'ReturnWorkspaceOutputs','on');
 [a,t]=val(o,1); q=val(o,69); u=val(o,4); c=val(o,10); x=val(o,15);
 assert(size(x,1)==p.samplesPerFrame && isequal(x,u.*c));
 disp([r' size(a) size(x) t(2)-t(1)]);
 save(sprintf('../one%d_%d.mat',r(1),r(2)),'a','q','u','c','x','t','p','-v7');
end
end

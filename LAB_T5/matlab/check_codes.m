function check_codes
% Follow the observed alternating pattern, without assuming the original index.
[m,p]=startlab(1,[69 15]);
p.symbolRate=300000; p.SF=15; p.codeSampleTime=1/p.symbolRate;
p.samplesPerFrame=p.frameSize*p.SF; assignin('base','p',p);
load_system('commseqgen3');
b=[m '/Walsh test'];
add_block(sprintf('commseqgen3/Walsh Code\nGenerator'),b,'Length','8','Index','7',...
 'SampleTime','p.codeSampleTime','SamplesPerFrame','p.samplesPerFrame');
set_param(blk(m,10),'Commented','through');
a=get_param(blk(m,8),'PortHandles'); h=get_param(blk(m,10),'PortHandles');
w=get_param(b,'PortHandles');
delete_line(m,a.Outport(1),h.Inport(1)); add_line(m,w.Outport(1),h.Inport(1));
o=sim(m,'ReturnWorkspaceOutputs','on');
[q,t]=val(o,69); x=val(o,15); c=real(x./repelem(q,p.SF,1));
assert(all(abs(diff(c(:)))>1.99)); disp(c(1:8,1)');
save('../walsh.mat','x','q','c','p','t','-v7');
end

function experiment_2(out)
[m,p]=startlab(2,[10 15 120 134]);
b=delaycode(m,140,120);
for d=[0 1 2 5]
 set_param(b,'DelayLength',num2str(d));
 o=sim(m,'ReturnWorkspaceOutputs','on');
 [c,t]=val(o,10); x=val(o,15); y=val(o,120); z=val(o,134);
 assert(isequal(y(:),x(:).*[zeros(d,1);c(1:end-d).']));
 disp([d size(y) mean(c(1:end-d).*c(1+d:end))]);
 save(sprintf('../two%d.mat',d),'c','t','x','y','z','p','d','-v7');
end
end

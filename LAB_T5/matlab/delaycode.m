function b=delaycode(m,src,dst)
s=get_param(blk(m,src),'PortHandles'); d=get_param(blk(m,dst),'PortHandles');
delete_line(m,s.Outport(1),d.Inport(2));
b=[m '/Code delay'];
xy=get_param(blk(m,dst),'Position');
if src==140, set_param(blk(m,src),'Position',[910 257 1040 283]); end
if src==140, xy(1:2)=[1155 202]; end
add_block('simulink/Discrete/Delay',b,'InputProcessing','Columns as channels (frame based)',...
 'DelayLength','1','Position',xy([1 2 1 2])+[-100 50 -50 85]);
h=get_param(b,'PortHandles');
add_line(m,s.Outport(1),h.Inport(1),'autorouting','on');
add_line(m,h.Outport(1),d.Inport(2),'autorouting','on');
disp(get_param(b,'InputProcessing'));
end



function tap(m,ids)
% Log each output in frame order, without modifying original branches.
for id=ids
 b=blk(m,id); ph=get_param(b,'PortHandles');
 for j=1:numel(ph.Outport)
  if id==103 && j==1, continue; end
  name=sprintf('v%d_%d',id,j);
  h=add_block('simulink/Sinks/To Workspace',[m '/' name],...
     'VariableName',name,'SaveFormat','Timeseries','MaxDataPoints','inf');
  dst=get_param(h,'PortHandles');
  add_line(m,ph.Outport(j),dst.Inport,'autorouting','off');
 end
end
end


function experiment_7(~,offsets)
% Convert frame-based timeseries and variable-size timetable signals.
if nargin<2, offsets=[0 37 350]; end
for df=offsets
 for v=1:3
  fn=sprintf('../rx%d_%d.mat',df,v);
  assert(isfile(fn),fn);
  load(fn,'record','ref','stages');
  d=struct('ref',ref,'time',record.v103_3.Time);
  for field=fieldnames(record)'
   name=field{1}; d.(name)=frames(record.(name));
   disp([name ' ' mat2str(cellfun(@numel,d.(name)(1:min(3,end))))]);
  end
  for k=1:stages.numElements
   el=stages.get(k); disp(el.Name)
   if any(strcmp(el.Name,{'stage48','stage47','stage56'}))
    x=frames(el.Values);
    d.(el.Name)=vertcat(x{:});
   end
  end
  save(sprintf('../data%d_%d.mat',df,v),'-struct','d','-v7');
 end
end
end

function c=frames(s)
x=s.Data;
if istimetable(s) && iscell(x)
 c=cellfun(@(a) double(a(:)),x(:),'UniformOutput',false);
else
 if istimetable(s) || s.IsTimeFirst, x=permute(x,[2:ndims(x) 1]); end
 x=reshape(double(x),[],numel(s.Time));
 c=num2cell(x,1);
end
end

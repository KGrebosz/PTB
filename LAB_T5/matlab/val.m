function [x,t]=val(o,id,j)
if nargin<3,j=1;end
s=o.get(sprintf('v%d_%d',id,j));
t=s.Time; x=s.Data;
if s.IsTimeFirst, x=permute(x,[2:ndims(x) 1]); end
x=reshape(double(x),[],numel(t));
end

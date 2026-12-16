function [m,p]=startlab(i,ids)
m=sprintf('zad%d',i);
load_system(m);
disp(get_param(m,'InitFcn'));
p=evalin('base','p');
set_param(m,'InitFcn','');
tap(m,ids);
end

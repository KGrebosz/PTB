function verify_environment
disp(version);
for name=["simulink","comm","dsp","signal"]
 v=ver(char(name)); assert(~isempty(v),'Missing %s',name);
 disp([v.Name ' ' v.Version]);
end
end

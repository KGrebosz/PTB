function path=blk(m,id)
path=getfullname(Simulink.ID.getHandle(sprintf('%s:%d',m,id)));
end

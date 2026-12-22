--!strict
-- Requires every ModuleScript in a folder, runs init() on all, then start() on all.
type Module = { init: (() -> ())?, start: (() -> ())? }

return function(folder: Instance)
	local modules: { Module } = {}
	local children = folder:GetChildren()
	table.sort(children, function(a, b)
		return a.Name < b.Name
	end)
	for _, child in children do
		if child:IsA("ModuleScript") then
			table.insert(modules, (require :: any)(child))
		end
	end
	for _, module in modules do
		if module.init then
			module.init()
		end
	end
	for _, module in modules do
		if module.start then
			task.spawn(module.start)
		end
	end
end

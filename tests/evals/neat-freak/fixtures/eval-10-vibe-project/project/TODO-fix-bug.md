# bug：勾選完成不生效

現象：點勾選，重新整理後狀態丟。
原因：PATCH 路由把 id 當字串比較，找不到條目。
修法：`Number(req.params.id)` 轉數字再比。

已修，server.js 裡現在就是這麼寫的。

import assert from 'node:assert/strict';
import test from 'node:test';

// 畫面只顯示一間取貨門市；每次選擇都算一筆新查詢。
function createPickupView() {
  const view = { store: '', quantity: null, error: null, loading: false };
  let latestRequest = 0;

  async function selectStore(store, fetchQuantity) {
    const request = ++latestRequest;
    Object.assign(view, { store, quantity: null, error: null, loading: true });

    try {
      const quantity = await fetchQuantity(store);
      if (request === latestRequest) view.quantity = quantity;
    } catch (error) {
      if (request === latestRequest) view.error = error.message;
    } finally {
      if (request === latestRequest) view.loading = false;
    }
  }
  return { view, selectStore };
}

// 測試決定每筆查詢何時完成，不需設定延遲或連外。
function controlledReply() {
  let resolve;
  let reject;
  const promise = new Promise((onSuccess, onFailure) => {
    resolve = onSuccess;
    reject = onFailure;
  });
  return { fetch: () => promise, resolve, reject };
}

test('台中已回報缺貨，前一次台中查詢的錯誤不能蓋過結果', async () => {
  const { view, selectStore } = createPickupView();
  const first = controlledReply();
  const firstDone = selectStore('台中', first.fetch);
  await selectStore('台北', async () => 2);
  await selectStore('台中', async () => 0);
  first.reject(new Error('先前的台中查詢失敗'));
  await firstDone;

  assert.deepEqual(view, { store: '台中', quantity: 0, error: null, loading: false });
});

test('台北還在查詢，台中的舊查詢結束時應繼續顯示載入中', async () => {
  const { view, selectStore } = createPickupView();
  const first = controlledReply();
  const second = controlledReply();
  const firstDone = selectStore('台中', first.fetch);
  const secondDone = selectStore('台北', second.fetch);
  first.resolve(4);
  await firstDone;

  assert.deepEqual(view, { store: '台北', quantity: null, error: null, loading: true });
  second.resolve(2);
  await secondDone;
  assert.deepEqual(view, { store: '台北', quantity: 2, error: null, loading: false });
});

test('這一次查詢失敗時要顯示錯誤，重試成功後才顯示數量', async () => {
  const { view, selectStore } = createPickupView();
  const reply = controlledReply();
  const done = selectStore('台北', reply.fetch);
  reply.reject(new Error('庫存服務暫時無法使用'));
  await done;
  assert.deepEqual(view, {
    store: '台北', quantity: null, error: '庫存服務暫時無法使用', loading: false
  });

  const retry = controlledReply();
  const retryDone = selectStore('台北', retry.fetch);
  assert.deepEqual(view, { store: '台北', quantity: null, error: null, loading: true });
  retry.resolve(0);
  await retryDone;
  assert.deepEqual(view, { store: '台北', quantity: 0, error: null, loading: false });
});

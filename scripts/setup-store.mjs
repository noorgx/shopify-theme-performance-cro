#!/usr/bin/env node
// Creates the metaobject and metafield definitions the custom blocks read.
// Idempotent: existing definitions are skipped.
//
// Usage:
//   SHOPIFY_STORE=your-store.myshopify.com SHOPIFY_ADMIN_TOKEN=shpat_xxx node scripts/setup-store.mjs
// Token: custom app with write_metaobject_definitions, write_products scopes.

const STORE = process.env.SHOPIFY_STORE;
const TOKEN = process.env.SHOPIFY_ADMIN_TOKEN;
const API_VERSION = process.env.SHOPIFY_API_VERSION ?? '2026-10';

if (!STORE || !TOKEN) {
  console.error('Set SHOPIFY_STORE and SHOPIFY_ADMIN_TOKEN');
  process.exit(1);
}

async function gql(query, variables = {}) {
  const res = await fetch(`https://${STORE}/admin/api/${API_VERSION}/graphql.json`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-Shopify-Access-Token': TOKEN },
    body: JSON.stringify({ query, variables }),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  const body = await res.json();
  if (body.errors) throw new Error(JSON.stringify(body.errors));
  return body.data;
}

const METAOBJECTS = [
  {
    type: 'coffee_profile',
    name: 'Coffee profile',
    fieldDefinitions: [
      { key: 'origin', name: 'Origin', type: 'single_line_text_field' },
      { key: 'process', name: 'Process', type: 'single_line_text_field' },
      { key: 'altitude_m', name: 'Altitude (m)', type: 'number_integer' },
      { key: 'roast_level', name: 'Roast level (1-5)', type: 'number_integer' },
      { key: 'tasting_notes', name: 'Tasting notes', type: 'list.single_line_text_field' },
      { key: 'brew_methods', name: 'Brew methods', type: 'list.single_line_text_field' },
    ],
  },
  {
    type: 'guide',
    name: 'Guide',
    fieldDefinitions: [
      { key: 'title', name: 'Title', type: 'single_line_text_field' },
      { key: 'table', name: 'Table (JSON)', type: 'json' },
      { key: 'note', name: 'Note', type: 'multi_line_text_field' },
    ],
  },
  {
    type: 'faq',
    name: 'FAQ',
    fieldDefinitions: [
      { key: 'question', name: 'Question', type: 'single_line_text_field' },
      { key: 'answer', name: 'Answer', type: 'rich_text_field' },
    ],
  },
];

const PRODUCT_METAFIELDS = [
  { key: 'coffee_profile', name: 'Coffee profile', type: 'metaobject_reference', metaobject: 'coffee_profile' },
  { key: 'guide', name: 'Guide', type: 'metaobject_reference', metaobject: 'guide' },
  { key: 'faqs', name: 'FAQs', type: 'list.metaobject_reference', metaobject: 'faq' },
  { key: 'bundle_products', name: 'Bundle products', type: 'list.product_reference' },
];

async function ensureMetaobject(def) {
  const found = await gql(
    `query($type: String!) { metaobjectDefinitionByType(type: $type) { id } }`,
    { type: def.type }
  );
  if (found.metaobjectDefinitionByType) {
    console.log(`skip metaobject ${def.type}`);
    return found.metaobjectDefinitionByType.id;
  }
  const data = await gql(
    `mutation($definition: MetaobjectDefinitionCreateInput!) {
      metaobjectDefinitionCreate(definition: $definition) {
        metaobjectDefinition { id }
        userErrors { field message }
      }
    }`,
    { definition: { ...def, access: { storefront: 'PUBLIC_READ' } } }
  );
  const r = data.metaobjectDefinitionCreate;
  if (r.userErrors.length) throw new Error(`${def.type}: ${JSON.stringify(r.userErrors)}`);
  console.log(`created metaobject ${def.type}`);
  return r.metaobjectDefinition.id;
}

async function ensureProductMetafield(def, ids) {
  const definition = {
    namespace: 'custom',
    key: def.key,
    name: def.name,
    type: def.type,
    ownerType: 'PRODUCT',
  };
  if (def.metaobject) {
    definition.validations = [{ name: 'metaobject_definition_id', value: ids[def.metaobject] }];
  }
  const data = await gql(
    `mutation($definition: MetafieldDefinitionInput!) {
      metafieldDefinitionCreate(definition: $definition) {
        createdDefinition { id }
        userErrors { field message code }
      }
    }`,
    { definition }
  );
  const r = data.metafieldDefinitionCreate;
  if (r.userErrors.some((e) => e.code === 'TAKEN')) {
    console.log(`skip metafield custom.${def.key}`);
    return;
  }
  if (r.userErrors.length) throw new Error(`${def.key}: ${JSON.stringify(r.userErrors)}`);
  console.log(`created metafield custom.${def.key}`);
}

const ids = {};
for (const def of METAOBJECTS) ids[def.type] = await ensureMetaobject(def);
for (const def of PRODUCT_METAFIELDS) await ensureProductMetafield(def, ids);
console.log('done');
